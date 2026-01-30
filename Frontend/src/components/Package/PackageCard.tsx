import { Package } from '@/lib/types';
import Itinerary from './Itinerary';
import styles from './PackageCard.module.css';

interface PackageCardProps {
    pkg: Package;
}

export default function PackageCard({ pkg }: PackageCardProps) {
    return (
        <div className={`glass-panel ${styles.card}`}>
            <h3 className={styles.title}>{pkg.title}</h3>
            <p className={styles.description}>{pkg.description}</p>

            <div className={styles.itineraryWrapper}>
                <Itinerary days={pkg.days} />
            </div>
        </div>
    );
}
